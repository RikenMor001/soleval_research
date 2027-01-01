
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract Candidate_pack_4_4_2 {

    function pack_4_4(bytes4 left, bytes4 right) internal pure returns (bytes8 result) {
    assembly {
        result := or(shl(32, left), right)
    }
}

    
    function pack(
        bytes4 left,
        bytes4 right
    ) external pure returns (bytes8) {
        return pack_4_4(left, right);
    }


}
