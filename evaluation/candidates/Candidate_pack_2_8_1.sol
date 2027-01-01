
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract Candidate_pack_2_8_1 {

    function pack_2_8(bytes2 left, bytes8 right) internal pure returns (bytes10 result) {
    assembly {
        result := or(shl(64, left), right)
    }
}

    
    function pack(
        bytes2 left,
        bytes8 right
    ) external pure returns (bytes10) {
        return pack_2_8(left, right);
    }


}
