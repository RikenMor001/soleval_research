
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract Candidate_pack_2_20_2 {

    function pack_2_20(bytes2 left, bytes20 right) internal pure returns (bytes22 result) {
    assembly {
        result := or(shl(160, left), right)
    }
}

    
    function pack(
        bytes2 left,
        bytes20 right
    ) external pure returns (bytes22) {
        return pack_2_20(left, right);
    }


}
